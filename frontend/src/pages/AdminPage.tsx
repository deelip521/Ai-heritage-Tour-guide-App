import React, { useEffect, useState } from 'react';
import {
  BookOpen,
  Database,
  FileText,
  Landmark,
  Plus,
  ShieldCheck,
  Trash2,
  Upload,
} from 'lucide-react';
import { api } from '../services/api';
import type {
  AdminStats,
  CulturalArticle,
  DestinationSummary,
  KnowledgeDocument,
} from '../types';

type Tab = 'destinations' | 'knowledge' | 'culture';

export const AdminPage: React.FC = () => {
  const [tab, setTab] = useState<Tab>('destinations');
  const [stats, setStats] = useState<AdminStats | null>(null);
  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [docs, setDocs] = useState<KnowledgeDocument[]>([]);
  const [articles, setArticles] = useState<CulturalArticle[]>([]);
  const [statusMsg, setStatusMsg] = useState('');

  // New Destination form
  const [dName, setDName] = useState('');
  const [dCity, setDCity] = useState('');
  const [dState, setDState] = useState('Karnataka');
  const [dCategory, setDCategory] = useState('Historical Monuments');
  const [dPeriod, setDPeriod] = useState('');
  const [dLat, setDLat] = useState('16.8222');
  const [dLon, setDLon] = useState('75.7364');
  const [dShort, setDShort] = useState('');
  const [dHistory, setDHistory] = useState('');
  const [dArch, setDArch] = useState('');
  const [dImg, setDImg] = useState(
    'https://commons.wikimedia.org/wiki/Special:FilePath/Gol_Gumbaz_Bijapur.jpg?width=1200'
  );

  // New Knowledge Document form
  const [kTitle, setKTitle] = useState('');
  const [kSource, setKSource] = useState('Archaeological Survey of India');
  const [kUrl, setKUrl] = useState('https://asi.nic.in/');
  const [kDestId, setKDestId] = useState<string>('');
  const [kContent, setKContent] = useState('');
  const [kFile, setKFile] = useState<File | null>(null);

  // New Cultural Article form
  const [cTitle, setCTitle] = useState('');
  const [cCategory, setCCategory] = useState('Indian Traditions');
  const [cRegion, setCRegion] = useState('Karnataka');
  const [cSummary, setCSummary] = useState('');
  const [cContent, setCContent] = useState('');

  const loadAll = async () => {
    const [st, destRes, docRes, cultRes] = await Promise.all([
      api.getAdminStats(),
      api.listDestinations({ page_size: 50, sort: 'newest' }),
      api.listKnowledgeDocs(),
      api.listCulture(),
    ]);
    setStats(st);
    setDestinations(destRes.items);
    setDocs(docRes);
    setArticles(cultRes.items);
  };

  useEffect(() => {
    loadAll().catch(() => {});
  }, []);

  const flash = (msg: string) => {
    setStatusMsg(msg);
    setTimeout(() => setStatusMsg(''), 3500);
  };

  const handleCreateDestination = async (e: React.FormEvent) => {
    e.preventDefault();
    await api.createDestination({
      name: dName,
      city: dCity,
      state: dState,
      country: 'India',
      latitude: parseFloat(dLat) || 20.5,
      longitude: parseFloat(dLon) || 78.9,
      category: dCategory,
      historical_period: dPeriod,
      short_description: dShort,
      detailed_history: dHistory,
      architecture: dArch,
      cultural_significance: dShort,
      image_url: dImg,
      sources: [{ title: dName, publisher: 'Admin Verified Record', url: 'https://asi.nic.in/' }],
    });
    setDName('');
    setDCity('');
    setDPeriod('');
    setDShort('');
    setDHistory('');
    setDArch('');
    flash('Destination created and indexed in RAG knowledge base.');
    loadAll();
  };

  const handleDeleteDestination = async (id: number) => {
    await api.deleteDestination(id);
    flash('Destination removed.');
    loadAll();
  };

  const handleAddKnowledge = async (e: React.FormEvent) => {
    e.preventDefault();
    if (kFile) {
      const fd = new FormData();
      fd.append('title', kTitle);
      fd.append('source_name', kSource);
      fd.append('source_url', kUrl);
      if (kDestId) fd.append('destination_id', kDestId);
      fd.append('file', kFile);
      await api.uploadKnowledgeFile(fd);
    } else {
      await api.addKnowledgeDoc({
        title: kTitle,
        source_name: kSource,
        source_url: kUrl,
        destination_id: kDestId ? Number(kDestId) : null,
        content: kContent,
      });
    }
    setKTitle('');
    setKContent('');
    setKFile(null);
    flash('Knowledge document chunked & indexed for RAG.');
    loadAll();
  };

  const handleCreateCulture = async (e: React.FormEvent) => {
    e.preventDefault();
    await api.createCultureArticle({
      title: cTitle,
      category: cCategory,
      region: cRegion,
      summary: cSummary,
      content: cContent,
      image_url:
        'https://commons.wikimedia.org/wiki/Special:FilePath/Stone_chariot_at_Vittala_temple,_Hampi.jpg?width=1200',
    });
    setCTitle('');
    setCSummary('');
    setCContent('');
    flash('Cultural article published.');
    loadAll();
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-[#E6DCCB] pb-6">
        <div>
          <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-widest text-[#B8862D]">
            <ShieldCheck className="h-4 w-4" /> Role-Protected Admin Console
          </span>
          <h1 className="mt-1 font-serif-display text-4xl font-bold text-[#231F1B]">
            Heritage Curation &amp; RAG Studio
          </h1>
        </div>
        {statusMsg && (
          <div className="rounded-xl bg-emerald-50 border border-emerald-200 px-4 py-2 text-xs font-semibold text-emerald-800">
            {statusMsg}
          </div>
        )}
      </div>

      {/* Stats */}
      {stats && (
        <div className="mt-6 grid grid-cols-2 gap-4 sm:grid-cols-5">
          {[
            { label: 'Destinations', value: stats.total_destinations },
            { label: 'RAG Documents', value: stats.total_knowledge_documents },
            { label: 'Vector Chunks', value: stats.total_knowledge_chunks },
            { label: 'Registered Users', value: stats.total_users },
            { label: 'AI Sessions', value: stats.total_chat_sessions },
          ].map((s) => (
            <div key={s.label} className="rounded-2xl border border-[#E6DCCB] bg-white p-4">
              <p className="font-serif-display text-3xl font-bold text-[#231F1B]">{s.value}</p>
              <p className="text-xs text-[#5E544A]">{s.label}</p>
            </div>
          ))}
        </div>
      )}

      {/* Tabs */}
      <div className="mt-8 flex flex-wrap gap-2">
        {[
          { id: 'destinations' as Tab, label: 'Heritage Destinations', icon: Landmark },
          { id: 'knowledge' as Tab, label: 'RAG Knowledge Base', icon: Database },
          { id: 'culture' as Tab, label: 'Cultural Articles', icon: BookOpen },
        ].map(({ id, label, icon: Icon }) => (
          <button
            key={id}
            type="button"
            onClick={() => setTab(id)}
            className={`inline-flex items-center gap-2 rounded-xl px-4 py-2.5 text-xs font-semibold transition ${
              tab === id
                ? 'bg-[#A64B2A] text-white'
                : 'border border-[#DCD0BC] bg-white text-[#5E544A]'
            }`}
          >
            <Icon className="h-4 w-4" />
            {label}
          </button>
        ))}
      </div>

      {tab === 'destinations' && (
        <div className="mt-6 grid gap-8 lg:grid-cols-12">
          <form
            onSubmit={handleCreateDestination}
            className="space-y-3 rounded-2xl border border-[#E6DCCB] bg-white p-6 lg:col-span-5"
          >
            <h2 className="font-serif-display text-2xl font-bold">Add Heritage Destination</h2>
            <input
              required
              placeholder="Monument Name (e.g. Gol Gumbaz)"
              value={dName}
              onChange={(e) => setDName(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <div className="grid grid-cols-2 gap-2">
              <input
                required
                placeholder="City"
                value={dCity}
                onChange={(e) => setDCity(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              />
              <input
                required
                placeholder="State"
                value={dState}
                onChange={(e) => setDState(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              />
            </div>
            <div className="grid grid-cols-2 gap-2">
              <select
                value={dCategory}
                onChange={(e) => setDCategory(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              >
                <option>Historical Monuments</option>
                <option>Ancient Temples</option>
                <option>Forts and Palaces</option>
                <option>Archaeological Sites</option>
                <option>UNESCO World Heritage Sites</option>
                <option>Museums</option>
              </select>
              <input
                required
                placeholder="Historical Period"
                value={dPeriod}
                onChange={(e) => setDPeriod(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              />
            </div>
            <div className="grid grid-cols-2 gap-2">
              <input
                required
                placeholder="Latitude"
                value={dLat}
                onChange={(e) => setDLat(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              />
              <input
                required
                placeholder="Longitude"
                value={dLon}
                onChange={(e) => setDLon(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              />
            </div>
            <input
              required
              placeholder="Image URL"
              value={dImg}
              onChange={(e) => setDImg(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <textarea
              required
              rows={2}
              placeholder="Short description"
              value={dShort}
              onChange={(e) => setDShort(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <textarea
              required
              rows={3}
              placeholder="Detailed history"
              value={dHistory}
              onChange={(e) => setDHistory(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <textarea
              required
              rows={2}
              placeholder="Architecture details"
              value={dArch}
              onChange={(e) => setDArch(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <button
              type="submit"
              className="inline-flex w-full items-center justify-center gap-1.5 rounded-xl bg-[#B8862D] py-2.5 text-xs font-semibold text-white"
            >
              <Plus className="h-4 w-4" /> Add Destination
            </button>
          </form>

          <div className="rounded-2xl border border-[#E6DCCB] bg-white p-6 lg:col-span-7">
            <h2 className="font-serif-display text-2xl font-bold">
              Existing Destinations ({destinations.length})
            </h2>
            <div className="mt-4 max-h-[540px] space-y-2 overflow-y-auto">
              {destinations.map((d) => (
                <div
                  key={d.id}
                  className="flex items-center justify-between rounded-xl border border-[#EFE6D5] bg-[#FAF6EE] px-4 py-2.5"
                >
                  <div>
                    <p className="text-sm font-semibold text-[#231F1B]">{d.name}</p>
                    <p className="text-xs text-[#7B5E47]">
                      {d.city}, {d.state} • {d.category}
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={() => handleDeleteDestination(d.id)}
                    aria-label={`Delete ${d.name}`}
                    className="rounded-lg p-1.5 text-[#7B5E47] hover:bg-white hover:text-[#A64B2A]"
                  >
                    <Trash2 className="h-4 w-4" />
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {tab === 'knowledge' && (
        <div className="mt-6 grid gap-8 lg:grid-cols-12">
          <form
            onSubmit={handleAddKnowledge}
            className="space-y-3 rounded-2xl border border-[#E6DCCB] bg-white p-6 lg:col-span-5"
          >
            <h2 className="font-serif-display text-2xl font-bold">
              Register Verified RAG Document
            </h2>
            <input
              required
              placeholder="Document Title"
              value={kTitle}
              onChange={(e) => setKTitle(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <input
              required
              placeholder="Source Publisher (e.g. ASI / UNESCO)"
              value={kSource}
              onChange={(e) => setKSource(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <input
              placeholder="Reference URL"
              value={kUrl}
              onChange={(e) => setKUrl(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <select
              value={kDestId}
              onChange={(e) => setKDestId(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            >
              <option value="">General Indian Heritage</option>
              {destinations.map((d) => (
                <option key={d.id} value={d.id}>
                  Link to: {d.name}
                </option>
              ))}
            </select>

            <div className="rounded-xl border border-dashed border-[#DCD0BC] bg-[#FAF6EE] p-3 text-xs">
              <label className="flex cursor-pointer items-center gap-2 font-medium text-[#7B5E47]">
                <Upload className="h-4 w-4 text-[#B8862D]" />
                <span>{kFile ? kFile.name : 'Optional: Upload .txt or .md document'}</span>
                <input
                  type="file"
                  accept=".txt,.md"
                  className="hidden"
                  onChange={(e) => setKFile(e.target.files?.[0] || null)}
                />
              </label>
            </div>

            {!kFile && (
              <textarea
                required
                rows={5}
                minLength={30}
                placeholder="Paste verified historical text here to chunk & index..."
                value={kContent}
                onChange={(e) => setKContent(e.target.value)}
                className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              />
            )}

            <button
              type="submit"
              className="w-full rounded-xl bg-[#A64B2A] py-2.5 text-xs font-semibold text-white"
            >
              Index in RAG Vector Store
            </button>
          </form>

          <div className="rounded-2xl border border-[#E6DCCB] bg-white p-6 lg:col-span-7">
            <h2 className="font-serif-display text-2xl font-bold">
              Indexed Knowledge Sources ({docs.length})
            </h2>
            <div className="mt-4 max-h-[500px] space-y-2.5 overflow-y-auto">
              {docs.map((doc) => (
                <div
                  key={doc.id}
                  className="flex items-start justify-between rounded-xl border border-[#EFE6D5] bg-[#FAF6EE] p-3.5"
                >
                  <div>
                    <p className="flex items-center gap-1.5 text-sm font-semibold text-[#231F1B]">
                      <FileText className="h-4 w-4 text-[#B8862D]" />
                      {doc.title}
                    </p>
                    <p className="mt-0.5 text-xs text-[#7B5E47]">
                      {doc.source_name} • {doc.chunk_count} vector chunks indexed
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={async () => {
                      await api.deleteKnowledgeDoc(doc.id);
                      flash('Knowledge document removed.');
                      loadAll();
                    }}
                    className="rounded-lg p-1.5 text-[#7B5E47] hover:bg-white hover:text-[#A64B2A]"
                  >
                    <Trash2 className="h-4 w-4" />
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {tab === 'culture' && (
        <div className="mt-6 grid gap-8 lg:grid-cols-12">
          <form
            onSubmit={handleCreateCulture}
            className="space-y-3 rounded-2xl border border-[#E6DCCB] bg-white p-6 lg:col-span-5"
          >
            <h2 className="font-serif-display text-2xl font-bold">Publish Cultural Article</h2>
            <input
              required
              placeholder="Article Title"
              value={cTitle}
              onChange={(e) => setCTitle(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <div className="grid grid-cols-2 gap-2">
              <select
                value={cCategory}
                onChange={(e) => setCCategory(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              >
                <option>Indian Traditions</option>
                <option>Festivals</option>
                <option>Historical Art</option>
                <option>Traditional Architecture</option>
                <option>Regional Culture</option>
                <option>Historical Personalities</option>
                <option>Local Heritage Stories</option>
              </select>
              <input
                required
                placeholder="Region"
                value={cRegion}
                onChange={(e) => setCRegion(e.target.value)}
                className="rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
              />
            </div>
            <textarea
              required
              rows={2}
              placeholder="Summary"
              value={cSummary}
              onChange={(e) => setCSummary(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <textarea
              required
              rows={5}
              placeholder="Full cultural article content"
              value={cContent}
              onChange={(e) => setCContent(e.target.value)}
              className="w-full rounded-xl border border-[#DCD0BC] bg-[#FAF6EE] px-3 py-2 text-xs"
            />
            <button
              type="submit"
              className="w-full rounded-xl bg-[#B8862D] py-2.5 text-xs font-semibold text-white"
            >
              Publish Article
            </button>
          </form>

          <div className="rounded-2xl border border-[#E6DCCB] bg-white p-6 lg:col-span-7">
            <h2 className="font-serif-display text-2xl font-bold">
              Published Articles ({articles.length})
            </h2>
            <div className="mt-4 space-y-2.5">
              {articles.map((art) => (
                <div
                  key={art.id}
                  className="flex items-center justify-between rounded-xl border border-[#EFE6D5] bg-[#FAF6EE] px-4 py-3"
                >
                  <div>
                    <p className="text-sm font-semibold text-[#231F1B]">{art.title}</p>
                    <p className="text-xs text-[#7B5E47]">
                      {art.category} • {art.region}
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={async () => {
                      await api.deleteCultureArticle(art.id);
                      flash('Article removed.');
                      loadAll();
                    }}
                    className="rounded-lg p-1.5 text-[#7B5E47] hover:bg-white hover:text-[#A64B2A]"
                  >
                    <Trash2 className="h-4 w-4" />
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
