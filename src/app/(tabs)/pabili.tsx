import { MaterialCommunityIcons } from '@expo/vector-icons';
import { router } from 'expo-router';
import React, { useMemo, useState } from 'react';
import { ActivityIndicator, Pressable, ScrollView, SectionList, StyleSheet, Text, TextInput, View } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import StoreCard from '@/components/StoreCard';
import TypeStoreRow from '@/components/TypeStoreRow';
import { Chip, Empty } from '@/components/ui';
import { CATEGORIES, Category, Store } from '@/lib/data';
import { roadKm } from '@/lib/geo';
import { featuredStores, NEARBY_KM, PER_GROUP, SHOWN_CATEGORIES, topOfCategory, useNearbyStores } from '@/lib/nearby';
import { errandCount, useStore } from '@/lib/store';
import { colors, radius } from '@/lib/theme';

export default function Pabili() {
  const { state } = useStore();
  // Real stores within 6 km of the delivery address (Pabili's own + Google Maps), nearest first.
  const { stores, loading } = useNearbyStores(state.home.location);
  const kmFor = (s: { location: typeof state.home.location }) => roadKm(s.location, state.home.location);
  const [q, setQ] = useState('');
  const [cat, setCat] = useState<Category | null>(null);
  const [featured, setFeatured] = useState(false);
  const count = errandCount(state.errand);

  // Without a search: short lists of 5 (Featured, Food, Medicine, Hardware), big brands first.
  // With a search: every matching store in those groups, nearest first.
  const sections = useMemo(() => {
    const s = q.trim().toLowerCase();
    const shown = stores.filter((r) => SHOWN_CATEGORIES.includes(r.category));
    if (s) {
      const hits = shown.filter((r) => (!cat || r.category === cat) &&
        (`${r.name} ${r.tagline}`.toLowerCase().includes(s) || r.favorites.some((f) => f.toLowerCase().includes(s))));
      return hits.length ? [{ key: 'search', title: '', data: hits }] : [];
    }
    const groups: { key: string; title: string; data: Store[] }[] = [];
    if (!cat) groups.push({ key: 'featured', title: '⭐ Featured', data: featuredStores(stores).slice(0, PER_GROUP) });
    if (!featured) {
      for (const c of SHOWN_CATEGORIES) {
        if (cat && cat !== c) continue;
        const emoji = CATEGORIES.find((x) => x.key === c)?.emoji ?? '';
        groups.push({ key: c, title: `${emoji} ${c}`, data: topOfCategory(stores, c) });
      }
    }
    return groups.filter((g) => g.data.length);
  }, [q, cat, featured, stores]);

  return (
    <SafeAreaView edges={['top']} style={{ flex: 1, backgroundColor: colors.bg }}>
      <SectionList
        sections={sections}
        keyExtractor={(r) => r.id}
        stickySectionHeadersEnabled={false}
        renderSectionHeader={({ section }) => (section.title ? <Text style={styles.group}>{section.title}</Text> : null)}
        contentContainerStyle={{ padding: 16, paddingBottom: count ? 100 : 24 }}
        ListHeaderComponent={
          <View>
            <Text style={styles.h1}>Pabili</Text>
            <View style={styles.how}>
              <Text style={styles.howText}>
                Food, medicine, groceries or anything else: tell us what you need. A rider goes to the store, buys it, and brings it to you.
                You pay the rider back for the items (as on the receipt) plus the driver fee.
              </Text>
            </View>

            <Pressable style={styles.anyStore} onPress={() => router.push('/place-search?target=store')}>
              <View style={styles.anyIcon}><MaterialCommunityIcons name="storefront-outline" size={24} color={colors.primary} /></View>
              <View style={{ flex: 1, marginLeft: 12 }}>
                <Text style={{ fontWeight: '800', color: colors.text }}>Buy from any store</Text>
                <Text style={{ color: colors.muted, marginTop: 2 }}>Any restaurant, pharmacy, grocery or shop</Text>
              </View>
              <MaterialCommunityIcons name="chevron-right" size={22} color={colors.muted} />
            </Pressable>

            <Text style={styles.h2}>Stores near you</Text>
            <Text style={{ color: colors.muted, marginTop: -6, marginBottom: 10 }}>Within {NEARBY_KM} km of {state.home.name}</Text>
            <View style={styles.search}>
              <MaterialCommunityIcons name="magnify" size={22} color={colors.muted} />
              <TextInput value={q} onChangeText={setQ} placeholder="Search stores or items" placeholderTextColor={colors.muted} style={styles.input} />
            </View>
            <ScrollView horizontal showsHorizontalScrollIndicator={false} style={{ marginVertical: 14, marginHorizontal: -16 }} contentContainerStyle={{ paddingHorizontal: 16 }}>
              <Chip label="All" active={!cat && !featured} onPress={() => { setCat(null); setFeatured(false); }} />
              <Chip label="Featured" icon="⭐" active={featured} onPress={() => { setCat(null); setFeatured((v) => !v); }} />
              {CATEGORIES.filter((c) => SHOWN_CATEGORIES.includes(c.key)).map((c) => (
                <Chip key={c.key} label={c.key} icon={c.emoji} active={cat === c.key} onPress={() => { setFeatured(false); setCat(cat === c.key ? null : c.key); }} />
              ))}
            </ScrollView>
            {q.trim() ? <TypeStoreRow q={q} mode="start" card /> : null}
          </View>
        }
        renderItem={({ item }) => <StoreCard r={item} km={kmFor(item)} />}
        ListEmptyComponent={
          loading ? <ActivityIndicator color={colors.primary} style={{ marginTop: 24 }} /> : q.trim() || cat
            ? <Empty icon="store-search-outline" title="No matches" subtitle="Try another search, or ask the rider to buy from the store you typed (above)" />
            : featured
              ? <Empty icon="star-outline" title={`No featured stores within ${NEARBY_KM} km`} subtitle="Jollibee, SM, Gaisano, Mercury Drug, CitiHardware and other big stores appear here when one is near your address." />
              : <Empty icon="store-search-outline" title={`No stores found within ${NEARBY_KM} km`} subtitle="Tap “Buy from any store” above and type the store’s name — the rider can buy from any shop." />
        }
      />
      {state.errand.stops.length > 0 && (
        <Pressable style={styles.cartBar} onPress={() => router.push('/order')}>
          <View style={styles.badge}><Text style={{ color: colors.primary, fontWeight: '800' }}>{count}</Text></View>
          <Text style={[styles.cartText, { flex: 1 }]} numberOfLines={1}>
            Continue order · {state.errand.stops.length === 1 ? state.errand.stops[0].store.name : `${state.errand.stops.length} stores`}
          </Text>
          <MaterialCommunityIcons name="chevron-right" size={22} color="#fff" />
        </Pressable>
      )}
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  h1: { fontSize: 26, fontWeight: '800', color: colors.text, marginBottom: 10 },
  group: { fontSize: 17, fontWeight: '800', color: colors.text, marginTop: 14, marginBottom: 8 },
  h2: { fontSize: 18, fontWeight: '800', color: colors.text, marginTop: 20, marginBottom: 10 },
  how: { backgroundColor: colors.primarySoft, borderRadius: radius.md, padding: 12, marginBottom: 12 },
  howText: { color: colors.text, lineHeight: 20 },
  anyStore: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#fff', borderRadius: radius.lg, padding: 14, borderWidth: 1, borderColor: colors.border },
  anyIcon: { width: 44, height: 44, borderRadius: 22, backgroundColor: colors.primarySoft, alignItems: 'center', justifyContent: 'center' },
  search: {
    flexDirection: 'row', alignItems: 'center', paddingHorizontal: 12, borderRadius: radius.md, backgroundColor: '#fff',
    borderWidth: 1, borderColor: colors.border,
  },
  input: { flex: 1, paddingVertical: 12, marginLeft: 8, fontSize: 16, color: colors.text },
  cartBar: {
    position: 'absolute', left: 16, right: 16, bottom: 16, backgroundColor: colors.primary, borderRadius: radius.md,
    flexDirection: 'row', alignItems: 'center', padding: 14, gap: 10,
  },
  badge: { backgroundColor: '#fff', width: 28, height: 28, borderRadius: 14, alignItems: 'center', justifyContent: 'center' },
  cartText: { color: '#fff', fontWeight: '800', fontSize: 15 },
});
